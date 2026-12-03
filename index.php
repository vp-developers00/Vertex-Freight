<?php
/**
 * News page (latest posts), post archives and search results.
 *
 * @package Vertex_Freight
 */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
get_header();

$vf_news_page = is_home() && ! is_front_page();
$vf_crumb     = '';
if ( $vf_news_page ) {
	$vf_title = 'Transport and freight news';
	$vf_lead  = 'Weekly updates on what is moving Australian freight: fuel and costs, infrastructure projects, new trucks, electric vehicles and technology, and what they mean for businesses that ship goods.';
} elseif ( is_category() || is_tag() ) {
	$vf_title = single_term_title( '', false );
	$vf_lead  = wp_strip_all_tags( term_description() );
	$vf_crumb = $vf_title;
	if ( '' === trim( $vf_lead ) ) {
		$vf_lead = 'Articles about ' . strtolower( $vf_title ) . ' from the Vertex Freight team.';
	}
} elseif ( is_search() ) {
	/* translators: %s: search query. */
	$vf_title = sprintf( __( 'Search results for "%s"', 'vertex-freight' ), get_search_query() );
	$vf_lead  = '';
	$vf_crumb = __( 'Search', 'vertex-freight' );
} else {
	$vf_title = wp_strip_all_tags( get_the_archive_title() );
	$vf_lead  = '';
	$vf_crumb = $vf_title;
}
?>
<section class="page-hero"><?php echo vf_chevrons(); // phpcs:ignore WordPress.Security.EscapeOutput.OutputNotEscaped ?><div class="wrap">
	<nav class="crumbs" aria-label="Breadcrumb"><ol>
		<li><a href="<?php echo esc_url( vf_url( '' ) ); ?>">Home</a></li>
		<?php if ( $vf_news_page ) : ?>
		<li aria-current="page">News</li>
		<?php else : ?>
		<li><a href="<?php echo esc_url( vf_url( 'news' ) ); ?>">News</a></li>
		<li aria-current="page"><?php echo esc_html( $vf_crumb ); ?></li>
		<?php endif; ?>
	</ol></nav>
	<h1><?php echo esc_html( $vf_title ); ?></h1>
	<?php if ( $vf_lead ) : ?>
	<p class="lead"><?php echo esc_html( $vf_lead ); ?></p>
	<?php endif; ?>
</div></section>
<section class="band news-band"><div class="wrap cols">
	<div class="news-main">
	<?php if ( have_posts() ) : ?>
		<ol class="news-list">
		<?php
		while ( have_posts() ) :
			the_post();
			$vf_cats = get_the_category();
			$vf_cat  = ( $vf_cats && 'uncategorized' !== $vf_cats[0]->slug ) ? $vf_cats[0] : null;
			?>
			<li><article <?php post_class( 'news-item' ); ?>>
				<time class="news-date" datetime="<?php echo esc_attr( get_the_date( 'c' ) ); ?>"><span class="d"><?php echo esc_html( get_the_date( 'j' ) ); ?></span><span class="m"><?php echo esc_html( get_the_date( 'M Y' ) ); ?></span></time>
				<div class="news-text">
					<?php if ( has_post_thumbnail() ) : ?>
					<a class="news-thumb" href="<?php the_permalink(); ?>" tabindex="-1" aria-hidden="true"><?php the_post_thumbnail( 'medium_large', array( 'alt' => '' ) ); ?></a>
					<?php endif; ?>
					<h2><a href="<?php the_permalink(); ?>"><?php the_title(); ?></a></h2>
					<p><?php echo esc_html( vf_clip( get_the_excerpt(), 240 ) ); ?></p>
					<p class="news-foot">
						<a href="<?php the_permalink(); ?>">Read the article<span class="screen-reader-text">: <?php the_title(); ?></span></a>
						<?php if ( $vf_cat ) : ?>
						<span>Filed under <a href="<?php echo esc_url( get_category_link( $vf_cat ) ); ?>"><?php echo esc_html( $vf_cat->name ); ?></a></span>
						<?php endif; ?>
						<span><?php echo esc_html( vf_reading_minutes( get_the_ID() ) ); ?> min read</span>
					</p>
				</div>
			</article></li>
		<?php endwhile; ?>
		</ol>
		<?php
		the_posts_pagination(
			array(
				'mid_size'  => 1,
				'prev_text' => __( 'Newer', 'vertex-freight' ),
				'next_text' => __( 'Older', 'vertex-freight' ),
			)
		);
		?>
	<?php else : ?>
		<p><?php esc_html_e( 'No articles here yet. Check back soon, or call us on 0470 388 214 to talk about your freight.', 'vertex-freight' ); ?></p>
	<?php endif; ?>
	</div>
	<?php vf_news_aside( 0, false ); ?>
</div></section>
<?php
vf_cta_band( 'Need a transport partner?', 'Contract transport, local delivery, linehaul and interstate freight from Newcastle. Call 0470 388 214 or send a request, 24/7.' );
get_footer();
