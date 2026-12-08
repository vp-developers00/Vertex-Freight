<?php
/**
 * Single news article.
 *
 * @package Vertex_Freight
 */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
get_header();
while ( have_posts() ) :
	the_post();
	$vf_id    = get_the_ID();
	$vf_cats  = get_the_category();
	$vf_cat   = ( $vf_cats && 'uncategorized' !== $vf_cats[0]->slug ) ? $vf_cats[0] : null;
	$vf_upd   = ( get_the_modified_time( 'U' ) - get_the_time( 'U' ) ) > DAY_IN_SECONDS;
	$vf_thumb = has_post_thumbnail() && ! get_post_meta( $vf_id, '_jetpack_hide_featured_image', true );
	?>
<section class="page-hero post-hero"><?php echo vf_chevrons(); // phpcs:ignore WordPress.Security.EscapeOutput.OutputNotEscaped ?><div class="wrap">
	<nav class="crumbs" aria-label="Breadcrumb"><ol>
		<li><a href="<?php echo esc_url( vf_url( '' ) ); ?>">Home</a></li>
		<li><a href="<?php echo esc_url( vf_url( 'news' ) ); ?>">News</a></li>
		<?php if ( $vf_cat ) : ?>
		<li><a href="<?php echo esc_url( get_category_link( $vf_cat ) ); ?>"><?php echo esc_html( $vf_cat->name ); ?></a></li>
		<?php endif; ?>
		<li aria-current="page"><?php the_title(); ?></li>
	</ol></nav>
	<h1><?php the_title(); ?></h1>
	<p class="post-meta">
		<span><?php echo vf_icon( 'calendar' ); // phpcs:ignore WordPress.Security.EscapeOutput.OutputNotEscaped ?><time datetime="<?php echo esc_attr( get_the_date( 'c' ) ); ?>"><?php echo esc_html( get_the_date( 'j F Y' ) ); ?></time></span>
		<?php if ( $vf_upd ) : ?>
		<span>Updated <time datetime="<?php echo esc_attr( get_the_modified_date( 'c' ) ); ?>"><?php echo esc_html( get_the_modified_date( 'j F Y' ) ); ?></time></span>
		<?php endif; ?>
		<span><?php echo vf_icon( 'clock' ); // phpcs:ignore WordPress.Security.EscapeOutput.OutputNotEscaped ?><?php echo esc_html( vf_reading_minutes( $vf_id ) ); ?> min read</span>
		<span>By the Vertex Freight team</span>
	</p>
</div></section>
<section class="band post-band"><div class="wrap cols">
	<article <?php post_class( 'prose post-body' ); ?>>
		<?php if ( $vf_thumb ) : ?>
		<figure class="post-feature"><?php the_post_thumbnail( 'large', array( 'loading' => 'eager', 'fetchpriority' => 'high' ) ); ?>
		<?php $vf_cap = wp_get_attachment_caption( get_post_thumbnail_id() ); if ( $vf_cap ) : ?><figcaption><?php echo wp_kses( $vf_cap, array( 'a' => array( 'href' => true, 'rel' => true ) ) ); ?></figcaption><?php endif; ?></figure>
		<?php endif; ?>
		<?php the_content(); ?>
		<?php
		$vf_tags = get_the_tag_list( '<ul class="tag-list" aria-label="Topics"><li>', '</li><li>', '</li></ul>' );
		if ( $vf_tags && ! is_wp_error( $vf_tags ) ) {
			echo $vf_tags; // phpcs:ignore WordPress.Security.EscapeOutput.OutputNotEscaped
		}
		?>
		<p class="post-back"><a href="<?php echo esc_url( vf_url( 'news' ) ); ?>">See all news and updates</a></p>
	</article>
	<?php vf_news_aside( $vf_id ); ?>
</div></section>
	<?php
	vf_cta_band( 'Need a transport partner?', 'Contract transport, local delivery, linehaul and interstate freight from Newcastle. Call 0448 305 167 or send a request, 24/7.' );
endwhile;
get_footer();
